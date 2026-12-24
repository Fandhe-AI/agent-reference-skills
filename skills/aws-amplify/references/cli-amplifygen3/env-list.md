---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/list.html
---

# list

## Signature / Usage

### Description

List the environments of an Amplify app. Shows each environment’s name, type (preview, production, or custom), URL, and firewall log rates.

### Synopsis

```
  list
[--app <value>]
[--config <value>]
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

**To list the environments of an app**

The following `env list` example lists every environment attached to an app
with its type, URL, and firewall log sampling rates. Every app has a built-in
`preview` and `production` environment; any others you create are reported
as `CUSTOM`. `FIREWALL LOGS` shows `-` when firewall log sampling is not
configured. The host names in the output are fictitious and do not identify
live resources.

```bash
aws amplifygen3 env list \
    --app my-app
```

Output:

```
NAME        TYPE        URL                                    FIREWALL LOGS
production  PRODUCTION  https://production.my-app.example.com  -
preview     PREVIEW     https://preview.my-app.example.com     -
staging     CUSTOM      https://staging.my-app.example.com     -
```

To configure firewall log sampling for an environment, use
`aws amplifygen3 logs-config edit`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/env/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [env](./env.md)
- [env-create](./env-create.md)
- [env-delete](./env-delete.md)
- [env-edit](./env-edit.md)
- [env-get](./env-get.md)

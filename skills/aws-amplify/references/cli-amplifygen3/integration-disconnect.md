---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/disconnect.html
---

# disconnect

## Signature / Usage

### Description

Disconnect an integration from an app’s environment. The integration itself is kept and stays connected to any other environments. The app keeps the integration’s environment variables until the environment is deployed again. If the integration is not connected to the environment, the command does nothing.

### Synopsis

```
  disconnect
--name <value>
--env <value>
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

**To disconnect an integration from an environment**

The following `integration disconnect` example removes the connection between
an integration and one environment. The integration itself is kept and stays
connected to any other environments.

```bash
aws amplifygen3 integration disconnect \
    --name uploads-bucket \
    --app my-app \
    --env preview
```

Output:

```
Disconnected integration 'uploads-bucket' from environment 'preview' in app 'my-app'
```

The running app keeps the integration’s environment variables until the
environment is deployed again. If the integration is not connected to the
environment, the command does nothing.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration to disconnect. Shorthand: -n. |
| `--env` | string, required | — | Environment to disconnect the integration from, such as preview or production. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/disconnect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/disconnect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-delete](./integration-delete.md)
- [integration-edit](./integration-edit.md)
- [integration-get](./integration-get.md)
- [integration-list](./integration-list.md)

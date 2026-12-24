---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/disconnect.html
---

# disconnect

## Signature / Usage

### Description

Detach the network connector from an app environment, so the app goes back to sending traffic over the public internet. No connector name is needed: an environment has at most one connector per deployment stage (build or runtime), so `--env` plus the requested stages identify what to remove. Omit `--stage` to clear both the build and the runtime stage, which is the default; a stage that is not requested keeps whatever it is attached to now.

The connector itself is not deleted and stays available to other environments; to remove it, run `aws amplifygen3 network delete`. The change is saved on the environment, not in amplify.jsonc, and takes effect on the next deploy; deployments already running are unaffected. Detaching a stage that has no connector does nothing.

### Synopsis

```
  disconnect
--env <value>
[--stage <value>]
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

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string, required | — | Environment to detach the connector from, such as preview or production. No connector name is needed: whatever connector is attached to each requested stage is removed, starting with the next deploy. If omitted, the command prompts for it; in CI you must pass it. Shorthand: -e. |
| `--stage` | string | — | Stage to detach the connector from: build or runtime. Repeatable: pass `--stage` once per stage. Omit `--stage` to clear both stages. The order the stages are supplied in does not matter. No connector name is needed: `--env` plus the requested stages identify what to remove. A stage that is not requested keeps whatever it is attached to now. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/disconnect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/disconnect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [network](./network.md)
- [network-connect](./network-connect.md)
- [network-create](./network-create.md)
- [network-delete](./network-delete.md)
- [network-edit](./network-edit.md)
- [network-get](./network-get.md)
- [network-list](./network-list.md)

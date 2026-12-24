---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/connect.html
---

# connect

## Signature / Usage

### Description

Attach a network connector to an app environment, so the app can reach private resources in the connector’s VPC. An environment has at most one connector per deployment stage: build (while your app is built) and runtime (while it serves requests). Omit `--stage` to attach both the build and the runtime stage, which is the default; attaching replaces the connector already attached to each requested stage and leaves the stages it did not request unchanged.

The attachment is saved on the environment, not in amplify.jsonc, and takes effect on the next deploy; deployments already running are unaffected. To go back to the public internet, run `aws amplifygen3 network disconnect`.

### Synopsis

```
  connect
--name <value>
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
| `--name` | string, required | — | Name of the connector to attach. It must already exist (see `aws amplifygen3 network create`). If omitted, the command prompts for it; in CI you must pass it. Shorthand: -n. |
| `--env` | string, required | — | Environment to attach the connector to, such as preview or production. The connector replaces any connector already attached to each requested stage, starting with the next deploy. If omitted, the command prompts for it; in CI you must pass it. Shorthand: -e. |
| `--stage` | string | — | Stage to attach the connector to: build (while your app is built, for example to run a database migration) or runtime (while it serves requests). Repeatable: pass `--stage` once per stage. Omit `--stage` to attach both stages. The order the stages are supplied in does not matter. The connector named by `--name` is attached to every requested stage; a stage that is not requested keeps whatever it is attached to now. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/connect.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/connect.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [network](./network.md)
- [network-create](./network-create.md)
- [network-delete](./network-delete.md)
- [network-disconnect](./network-disconnect.md)
- [network-edit](./network-edit.md)
- [network-get](./network-get.md)
- [network-list](./network-list.md)

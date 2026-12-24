---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/resume.html
---

# resume

## Signature / Usage

### Description

Resume the app’s paused backend. The service pauses a backend on its own – when it goes idle, or when its database reaches its storage limit – so this is the only lifecycle action you take; there is no pause command.

Only a paused backend can be resumed. Resuming one that is already running, or already resuming, is an error rather than a no-op. A backend paused because its database hit the storage limit cannot be resumed at all.

The resume runs in the background. Check `aws amplifygen3 app get` for the backend to reach READY.

### Synopsis

```
  resume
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
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/resume.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/resume.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore](./backend-restore.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-seed](./backend-seed.md)
- [backend-user](./backend-user.md)

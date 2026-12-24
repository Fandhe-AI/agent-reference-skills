---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/disable.html
---

# disable

## Signature / Usage

### Description

Turn off access control for one or more environments, so their deployments are public again and no sign-in is needed. The app’s identity provider stays set up, so you can turn access control back on later with `aws amplifygen3 access-control enable`.

The command runs right away, without a confirmation prompt. An environment that already has access control off is not an error. Turning access control off takes a moment; pass `--watch` to wait until each environment is off, or check later with `aws amplifygen3 access-control list`. Repeat -e for several environments.

### Synopsis

```
  disable
[--app <value>]
--env <value>
[--watch]
[--timeout <value>]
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
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string, required | — | Environment to turn access control off for. Repeat the flag for several environments, for example -e preview -e production. Shorthand: -e. |
| `--watch` | boolean | — | Wait until each environment’s access control is turned off (or the removal fails), instead of returning right away. In CI or when run by an agent, the wait stops after 60 seconds unless you pass `--timeout`; the command then exits non-zero and reports that the change is still in progress. |
| `--timeout` | string | — | How long `--watch` waits before it stops, for example 30s, 5m, or 1h. Defaults to 10m in a terminal and 60s in CI or when run by an agent. Has no effect without `--watch`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/disable.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/disable.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [access-control](./access-control.md)
- [access-control-edit](./access-control-edit.md)
- [access-control-enable](./access-control-enable.md)
- [access-control-get](./access-control-get.md)
- [access-control-list](./access-control-list.md)

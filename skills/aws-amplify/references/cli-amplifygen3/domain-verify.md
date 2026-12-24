---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/verify.html
---

# verify

## Signature / Usage

### Description

Check whether a custom domain is active, meaning it is set up and serving. The command prints the domain’s status (active, verifying, deleting, or error) and exits 0 only when it is active, so a script can rely on it. Pass `--watch` to keep checking until the domain is active or fails.

### Synopsis

```
  verify
domain <value>
[--watch]
[--timeout <value>]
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
| `domain` | string, required | — | Domain to check, for example www.example.com. |
| `--watch` | boolean | — | Keep checking until the domain is active or fails, instead of checking once. In CI or when run by an agent, the wait stops after 60 seconds unless you pass `--timeout`; the command then exits non-zero and reports that the domain is still being verified. |
| `--timeout` | string | — | How long `--watch` waits before it stops, for example 30s, 5m, or 1h. Defaults to 10m in a terminal and 60s in CI or when run by an agent. Has no effect without `--watch`. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/verify.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/verify.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [domain](./domain.md)
- [domain-add](./domain-add.md)
- [domain-edit](./domain-edit.md)
- [domain-get](./domain-get.md)
- [domain-list](./domain-list.md)
- [domain-remove](./domain-remove.md)

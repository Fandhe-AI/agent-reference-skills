---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/list.html
---

# list

## Signature / Usage

### Description

List the domains of an app: its custom domains and the default URL Amplify gives each environment. Shows each domain’s environment, status, type (Custom or Default), and what it points to. With `--all-apps`, lists the custom domains of every app in your account instead.

### Synopsis

```
  list
[--app <value>]
[--config <value>]
[--all-apps]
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
| `--all-apps` | boolean | — | List the custom domains of every app in your account, with an extra column for the app. Default domains are not included. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [domain](./domain.md)
- [domain-add](./domain-add.md)
- [domain-edit](./domain-edit.md)
- [domain-get](./domain-get.md)
- [domain-remove](./domain-remove.md)
- [domain-verify](./domain-verify.md)

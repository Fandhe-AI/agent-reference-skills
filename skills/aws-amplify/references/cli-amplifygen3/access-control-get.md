---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/get.html
---

# get

## Signature / Usage

### Description

Show the access control setup of an app or of one environment.

Without -e, shows the app’s identity provider and every environment that has access control on. With -e, shows the environment’s scope, rule, rule conditions, and status, and fails if access control is not on for it. The OIDC client secret is never shown.

### Synopsis

```
  get
[--app <value>]
[--env <value>]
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
| `--env` | string | — | Environment to show. If omitted, the command shows the identity provider and the environments that have access control on. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [access-control](./access-control.md)
- [access-control-disable](./access-control-disable.md)
- [access-control-edit](./access-control-edit.md)
- [access-control-enable](./access-control-enable.md)
- [access-control-list](./access-control-list.md)

---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/list.html
---

# list

## Signature / Usage

### Description

List the environments of an app that have access control on, with the identity provider, rule, scope, and status of each. Rule conditions are not shown; see them with `aws amplifygen3 access-control get -e NAME`.

### Synopsis

```
  list
[--app <value>]
[--max-results <value>]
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
| `--max-results` | integer | — | Number of environments to fetch per request, from 1 to 100. All environments are listed either way. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [access-control](./access-control.md)
- [access-control-disable](./access-control-disable.md)
- [access-control-edit](./access-control-edit.md)
- [access-control-enable](./access-control-enable.md)
- [access-control-get](./access-control-get.md)

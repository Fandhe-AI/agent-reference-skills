---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/get.html
---

# get

## Signature / Usage

### Description

Show one custom domain: its status, the environment it serves or the domain it redirects to, how its DNS is managed, the state of its ownership check and certificate, and the DNS records to set up.

### Synopsis

```
  get
domain <value>
[--app <value>]
[--config <value>]
[--include-tags]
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
| `domain` | string, required | — | Domain to show, for example www.example.com. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--include-tags` | boolean | — | Also show the tags on the domain. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in Tags. Without this flag, the tags are not read. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [domain](./domain.md)
- [domain-add](./domain-add.md)
- [domain-edit](./domain-edit.md)
- [domain-list](./domain-list.md)
- [domain-remove](./domain-remove.md)
- [domain-verify](./domain-verify.md)

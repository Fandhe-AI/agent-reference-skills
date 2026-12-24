---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/remove.html
---

# remove

## Signature / Usage

### Description

Remove a custom domain from an app, after asking for confirmation. Any other domain of the app that redirects to this one is removed first, so no redirect is left pointing at a missing domain; the prompt names those domains. If you set up the DNS records yourself, the command reminds you to remove them.

Pass `--yes` to skip the prompt; it is required in a headless session such as CI (CI=true), where there is no prompt to answer.

### Synopsis

```
  remove
domain <value>
[--app <value>]
[--config <value>]
[--yes]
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
| `domain` | string, required | — | Domain to remove, for example www.example.com. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--yes` | boolean | — | Skip the confirmation prompt and delete the domain immediately. Required in a headless CI (CI=true) session, where there is no prompt to answer. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/remove.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/remove.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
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
- [domain-verify](./domain-verify.md)

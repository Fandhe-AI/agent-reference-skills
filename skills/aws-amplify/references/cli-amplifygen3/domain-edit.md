---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/edit.html
---

# edit

## Signature / Usage

### Description

Change where a custom domain points. Use -e to make it serve an environment (this also ends a redirect), `--redirect-to` to redirect it to another domain, or `--status-code` to change the status code of its redirect. The domain name cannot be changed.

With none of these flags, the command shows the current setting and lets you pick a change; in CI (CI=true), where it cannot prompt, it fails instead.

### Synopsis

```
  edit
domain <value>
[--env <value>]
[--redirect-to <value>]
[--no-redirect]
[--status-code <value>]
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
| `domain` | string, required | — | Domain to change, for example www.example.com. |
| `--env` | string | — | Environment the domain should serve. If the domain redirects, the redirect is removed. Shorthand: -e. |
| `--redirect-to` | string | — | Redirect the domain to this domain. The target must be an active domain of the same app. A redirect that already exists keeps its status code; a domain that was serving an environment gets status code 301. |
| `--no-redirect` | boolean | — | Stop redirecting, and serve the environment given with -e instead. Cannot be combined with `--redirect-to`. |
| `--status-code` | string | — | HTTP status code of the redirect: 301, 302, 307, or 308. With `--redirect-to`, sets that redirect’s status code. On its own, changes the status code of the domain’s current redirect and keeps its target. Cannot be combined with -e or `--no-redirect`.<br>• `301`<br>• `302`<br>• `307`<br>• `308` |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [domain](./domain.md)
- [domain-add](./domain-add.md)
- [domain-get](./domain-get.md)
- [domain-list](./domain-list.md)
- [domain-remove](./domain-remove.md)
- [domain-verify](./domain-verify.md)

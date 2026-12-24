---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/enable.html
---

# enable

## Signature / Usage

### Description

Turn on access control for one or more environments, so visitors must sign in before they can open a deployment. The app needs an identity provider first; set one up with `aws amplifygen3 access-control edit`. By default every deployment requires sign-in and anyone who signs in is allowed; change this with `--scope` and `--rule`.

Turning access control on takes a moment. The command waits briefly to confirm it; pass `--watch` to keep waiting until each environment is ready. Repeat -e for several environments.

### Synopsis

```
  enable
[--app <value>]
[--env <value>]
[--scope <value>]
[--rule <value>]
[--rule-conditions <value>]
[--client-token <value>]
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
| `--env` | string | — | Environment to turn access control on for. Defaults to preview. Repeat the flag for several environments, for example -e preview -e production. Shorthand: -e. |
| `--scope` | string | — | Which deployments require sign-in: ‘all’ (the default) for every deployment, or ‘non-active’ for every deployment except the active deployment, the one the environment URL serves, which stays public.<br>• `all`<br>• `non-active` |
| `--rule` | string | — | Who is allowed in after signing in: ‘any-authenticated-user’ (the default) for anyone who signs in, or ‘user-claims’ for only users whose token claims match `--rule-conditions`.<br>• `any-authenticated-user`<br>• `user-claims` |
| `--rule-conditions` | string | — | Conditions for `--rule` user-claims, as a JSON array of objects with key, operator, and value, for example `[{"key": "email", "operator": "ends-with", "value": "@example.com"}]`. The operator is equals, contains, begins-with, or ends-with. Up to 25 conditions. Required with `--rule` user-claims. |
| `--client-token` | string | — | A unique string that makes retries safe: running the command again with the same token does not repeat the change. |
| `--watch` | boolean | — | Wait until each environment’s access control is active or fails, instead of only checking briefly. In CI or when run by an agent, the wait stops after 60 seconds unless you pass `--timeout`; the command then exits non-zero and reports that the change is still in progress. |
| `--timeout` | string | — | How long `--watch` waits before it stops, for example 30s, 5m, or 1h. Defaults to 10m in a terminal and 60s in CI or when run by an agent. Has no effect without `--watch`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/enable.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/enable.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [access-control](./access-control.md)
- [access-control-disable](./access-control-disable.md)
- [access-control-edit](./access-control-edit.md)
- [access-control-get](./access-control-get.md)
- [access-control-list](./access-control-list.md)

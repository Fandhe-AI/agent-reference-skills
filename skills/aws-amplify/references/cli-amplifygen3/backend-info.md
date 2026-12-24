---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/info.html
---

# info

## Signature / Usage

### Description

Print an environment’s backend URL and publishable key: the two values a deployed app receives as AMPLIFY_BACKEND_URL and AMPLIFY_BACKEND_PUBLISHABLE_KEY. Use it to call the backend from a script or a test, for example to check row level security, without reading them out of a built bundle.

Both come from the environment’s active deployment. The URL is the AMPLIFY_BACKEND_URL it injected, which can be another host than the branch’s own URL that `branch get` shows. Before the first deployment, or when the active deployment does not say, the branch’s own URL is printed with a note that says so, and `--output` json gives BackendUrlSource BRANCH instead of DEPLOYMENT.

The key is the one `publishable-key list` marks [deployed]. Before the first deployment it is the branch’s only active key. If it cannot be told which key that is, the URL is still printed and the key is shown as unknown, with the reason. A publishable key grants the anonymous role and is safe to ship to a client. For one script, use `--output` json or `--query`, for example `--query BackendUrl --output text`.

### Synopsis

```
  info
[--app <value>]
[--env <value>]
[--branch-arn <value>]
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
| `--env` | string | — | Environment whose backend branch holds the key. Defaults to preview. Shorthand: -e. |
| `--branch-arn` | string | — | Target this branch ARN directly (`arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/<name>`), skipping `--app`/`--env` resolution. `aws amplifygen3 branch get` shows a branch ARN. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/info.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/info.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore](./backend-restore.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-resume](./backend-resume.md)
- [backend-seed](./backend-seed.md)
- [backend-user](./backend-user.md)

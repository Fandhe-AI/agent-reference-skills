---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/disable.html
---

# disable

## Signature / Usage

### Description

Remove the branch and pull-request preview URLs that point at a deployment, so they stop serving it. Only those URLs (routing aliases) are deleted. The deployment stays in history, and the deployment’s own URL, the DomainName shown by `aws amplifygen3 deployment get`, is not affected at all and keeps working. This command does not take a deployment offline. If no preview URL points at the deployment, the command does nothing.

You cannot disable the environment’s active deployment, because the environment’s own URL points at it and removing that would take the environment offline. Switch the environment to another deployment first with `aws amplifygen3 deployment promote` or `aws amplifygen3 rollback`.

### Synopsis

```
  disable
--id <value>
[--env <value>]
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

### Examples

**To take an old deployment offline**

The following `deployment disable` example removes the URLs that still point
at an old deployment, such as a branch or pull-request preview URL, so they
start returning an error. The deployment stays in history.

```bash
aws amplifygen3 deployment disable \
    --app my-app \
    --env preview \
    --id d-ghi789rst
```

Output:

```
Disabled deployment 'd-ghi789rst' in environment 'preview'. It now returns 404/503 and remains in history.
  Removed alias: pr-42
```

You cannot disable the deployment that is serving the environment, because that
would take the environment offline. Switch the environment to another
deployment first with `aws amplifygen3 deployment promote` or
`aws amplifygen3 rollback`.

If no URL points at the deployment, the command does nothing.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--id` | string, required | — | ID of the deployment whose preview URLs to remove. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. Find IDs with `aws amplifygen3 deployment list`. |
| `--env` | string | — | Environment the deployment belongs to. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/disable.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/disable.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The description says the command removes the branch and pull-request preview URLs and does not take a deployment offline, while the source's example is titled "To take an old deployment offline" and its output mentions 404/503. Both are kept as in the source; the description states that the deployment's own URL keeps working.

## Related

- [deployment](./deployment.md)
- [deployment-abort](./deployment-abort.md)
- [deployment-authorize](./deployment-authorize.md)
- [deployment-create](./deployment-create.md)
- [deployment-get](./deployment-get.md)
- [deployment-list](./deployment-list.md)
- [deployment-promote](./deployment-promote.md)

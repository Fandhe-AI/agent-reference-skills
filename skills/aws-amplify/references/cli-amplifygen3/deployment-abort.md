---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/abort.html
---

# abort

## Signature / Usage

### Description

Stop a gradual rollout that is in progress in an environment and send all traffic back to the previous deployment. The new deployment is kept in history, not deleted. The rollout is picked by `--env`, not by a deployment ID.

Only a rollout that is in progress can be stopped. If the environment’s rollout has already finished, was already stopped, or already sends all traffic to the new deployment, the command changes nothing and fails with exit 251. To go back to the previous deployment after a rollout has completed, run `aws amplifygen3 rollback`.

### Synopsis

```
  abort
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

**To stop a gradual rollout**

The following `deployment abort` example stops a rollout that is in progress
and sends all traffic back to the previous deployment. The new deployment is
kept in history, not deleted.

The rollout is picked by `--env`, not by a deployment ID, because an
environment has at most one rollout in progress.

```bash
aws amplifygen3 deployment abort \
    --app my-app \
    --env production
```

Output:

```
Stopped rollout for environment 'production'; traffic reverted to the previous stable deployment.
```

Only a rollout that is in progress can be stopped. If the environment’s
rollout has already finished, was already stopped, or already sends all
traffic to the new deployment, the command changes nothing and fails with
exit 251. To go back to the previous deployment after a rollout has
completed, run `aws amplifygen3 rollback`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string | — | Environment whose rollout to stop. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/abort.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/abort.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [deployment](./deployment.md)
- [deployment-authorize](./deployment-authorize.md)
- [deployment-create](./deployment-create.md)
- [deployment-disable](./deployment-disable.md)
- [deployment-get](./deployment-get.md)
- [deployment-list](./deployment-list.md)
- [deployment-promote](./deployment-promote.md)

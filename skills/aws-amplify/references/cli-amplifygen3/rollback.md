---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/rollback.html
---

# rollback

## Signature / Usage

### Description

Switch an environment back to its previous successful deployment. The environment URL moves from the active deployment to the newest successful deployment created before it. Newer deployments are skipped, such as a cancelled canary, so a rollback never moves forward. Nothing is rebuilt, and the change reaches all visitors in about 5 to 10 seconds. Each deployment’s own URL is not affected.

Pass `--id` to roll back only if that deployment is still the active one, which is useful in scripts. If the environment has no active deployment, or `--id` names a deployment that is not the active one, the command makes no change and exits 0. If `--id` names no deployment of the environment, the command fails with a not-found error. If no successful deployment is older than the active one, it fails. To switch to a specific deployment instead, use `aws amplifygen3 deployment promote`.

While a gradual rollout is in progress the command fails (exit 251): run `aws amplifygen3 deployment abort` instead, which stops the rollout and sends all traffic back to the previous deployment.

### Synopsis

```
  rollback
[--env <value>]
[--id <value>]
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

**Example 1: To roll an environment back to its previous deployment**

The following `rollback` example moves the environment URL from the
deployment it serves now to the newest successful deployment created before
it. Newer deployments, such as a cancelled canary, are skipped. Nothing is
rebuilt, and the change reaches all visitors in about 5 to 10 seconds. Each
deployment’s own URL is unaffected.

```bash
aws amplifygen3 rollback \
    --app my-app \
    --env production
```

Output:

```
Rolled back environment 'production' from deployment 'd-abc123xyz' to deployment 'd-def456uvw' (created 2026-11-10 14:05 PST), the newest succeeded deployment older than 'd-abc123xyz'. It now serves the environment domain.
  Visit:  https://production.my-app.example.com
```

If no successful deployment is older than the one being served, the command
fails and changes nothing.

**Example 2: To roll back only if a specific deployment is still serving**

The following `rollback` example rolls back only when `d-abc123xyz` is
still the deployment being served, which makes the command safe to run from a
script that might race with another change.

```bash
aws amplifygen3 rollback \
    --app my-app \
    --env production \
    --id d-abc123xyz
```

Output:

```
Rolled back environment 'production' from deployment 'd-abc123xyz' to the most recent succeeded deployment 'd-def456uvw'. It now serves the environment domain.
  Visit:  https://production.my-app.example.com
```

To move to a particular earlier deployment instead of the previous one, use
`aws amplifygen3 deployment promote`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string | — | Environment to roll back. Defaults to preview. Shorthand: -e. |
| `--id` | string | — | Roll back only if this deployment is the environment’s active deployment; otherwise the command makes no change. The ID must name a deployment of the environment, or the command fails with a not-found error. Find IDs with `aws amplifygen3 deployment list`. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/rollback.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/rollback.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [amplifygen3](./amplifygen3.md)
- [deploy](./deploy.md)
- [deployment](./deployment.md)

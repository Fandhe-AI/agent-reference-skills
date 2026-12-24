---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/promote.html
---

# promote

## Signature / Usage

### Description

Make an earlier deployment the environment’s active deployment, the one its environment URL serves. Use this to roll back, or forward, to a specific deployment. Nothing is rebuilt, and the change reaches all visitors in about 5 to 10 seconds. The previously active deployment stays in history and can be promoted again later. The deployment you promote must have succeeded.

To go back to the previous deployment without looking up its ID, use `aws amplifygen3 rollback`.

While a gradual rollout is in progress the command fails (exit 251): stop the rollout first with `aws amplifygen3 deployment abort`, or wait for it to finish.

### Synopsis

```
  promote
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

**To make an earlier deployment serve an environment**

The following `deployment promote` example switches an environment to an
earlier deployment. Nothing is rebuilt, and the change reaches all visitors in
about 5 to 10 seconds. The deployment that was serving before stays in history
and can be promoted again later. The deployment you promote must have succeeded and must be a deployment
of the `--env` environment; an ID of another environment fails with a
not-found error.

```bash
aws amplifygen3 deployment promote \
    --app my-app \
    --env production \
    --id d-def456uvw
```

Output:

```
Promoted deployment 'd-def456uvw' in environment 'production'. It now serves traffic for the environment domain.
  Visit:  https://production.my-app.example.com
```

To return to the previous deployment without looking up its ID, use
`aws amplifygen3 rollback`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--id` | string, required | — | ID of the deployment to promote. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. Find IDs with `aws amplifygen3 deployment list`. |
| `--env` | string | — | Environment the deployment belongs to. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/promote.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/promote.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [deployment](./deployment.md)
- [deployment-abort](./deployment-abort.md)
- [deployment-authorize](./deployment-authorize.md)
- [deployment-create](./deployment-create.md)
- [deployment-disable](./deployment-disable.md)
- [deployment-get](./deployment-get.md)
- [deployment-list](./deployment-list.md)

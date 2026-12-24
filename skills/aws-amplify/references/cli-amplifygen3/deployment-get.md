---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/get.html
---

# get

## Signature / Usage

### Description

Show details for one deployment: its ID, status, the status reason code and reason when there is one, creation time, commit (for git deployments), the backend branch it ran against (for an app with a backend), the migrations it applied and skipped, environment variables (sensitive values masked), and a deployment URL that reaches this deployment directly, bypassing any traffic split. By default the command shows the environment’s active deployment, or its newest one when no deployment is routed (before a first deployment succeeds); pass `--id` to pick another.

For a failed deployment, the output ends with the `aws amplifygen3 logs get` command that shows its full build and migration log.

If a gradual rollout is shifting traffic to a new deployment, the output also shows its progress: strategy, the canary deployment it moves traffic to and the stable one it moves it from, current stage, traffic split, status, elapsed time, and when it next advances. A deployment that succeeded during another deployment’s rollout is marked Queued: it gets no traffic until that rollout ends, and then starts its own. These values are a snapshot of when the command ran. Pass `--watch` to keep the view updating until the rollout and the deployment finish; for a queued deployment, until its own rollout ends.

### Synopsis

```
  get
[--id <value>]
[--watch]
[--app <value>]
[--env <value>]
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

### Examples

**Example 1: To show the deployment an environment is serving**

The following `deployment get` example shows the environment’s active
deployment. `Deployment URL` reaches that deployment directly, bypassing any
traffic split. Secret environment variables are masked. When no deployment is
routed (before a first deployment succeeds), it shows
the environment’s newest deployment and says so on stderr.

```bash
aws amplifygen3 deployment get \
    --app my-app \
    --env production
```

Output:

```
Deployment
  Deployment id:   d-abc123xyz
  Status:          SUCCEEDED
  CreatedAt:       2025-04-01 02:15 PDT
  Deployment URL:  d-abc123xyz.my-app.example.com
Environment variables
  API_URL     = https://api.example.com
  DB_PASSWORD = ******** (SENSITIVE)
```

**Example 2: To show a specific deployment**

The following `deployment get` example picks a deployment by ID instead of
using the environment’s active one.

```bash
aws amplifygen3 deployment get \
    --app my-app \
    --id d-def456uvw
```

Output:

```
Deployment
  Deployment id:   d-def456uvw
  Status:          SUCCEEDED
  Created:         2025-04-01 02:15 PDT
  Deployment URL:  d-def456uvw.my-app.example.com

Environment variables
  API_URL     = https://api.example.com
  DB_PASSWORD = ******** (SENSITIVE)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--id` | string | — | ID of the deployment to show. It must be a deployment of the `--env` environment; an ID of another environment fails with a not-found error. If omitted, shows the active deployment of the environment set by `--env`, or its newest deployment when none is routed. Fails if that environment has no deployment yet. During a gradual rollout, the active deployment is the stable one, which served before the rollout started. It stays the default until the rollout completes, even after the canary gets most of the traffic. Pass the canary’s ID to show it. |
| `--watch` | boolean | — | Keep the view updating until the rollout and the deployment finish (for a queued deployment, its own rollout), instead of printing it once. Exits non-zero if the deployment fails, the rollout is cancelled, or either is still running after 2 hours (for a queued deployment, 2 hours from the start of its own rollout). Press Ctrl-C to stop watching early. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment the deployment belongs to. Defaults to preview. Shorthand: -e. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--include-tags` | boolean | — | Also show the tags on the deployment. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in Tags. Without this flag, the tags are not read. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [deployment](./deployment.md)
- [deployment-abort](./deployment-abort.md)
- [deployment-authorize](./deployment-authorize.md)
- [deployment-create](./deployment-create.md)
- [deployment-disable](./deployment-disable.md)
- [deployment-list](./deployment-list.md)
- [deployment-promote](./deployment-promote.md)

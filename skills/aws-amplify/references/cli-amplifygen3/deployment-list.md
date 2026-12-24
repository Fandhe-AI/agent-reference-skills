---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/list.html
---

# list

## Signature / Usage

### Description

List the deployments of an Amplify app, across all environments or for one environment with `--env`. Shows each deployment’s ID, environment, status, creation time, and URL (the deployment’s own address, which serves that deployment whichever one is active). Each environment’s active deployment, the one its environment URL serves, is marked (ACTIVE) after its ID, so a rollback shows as the mark moving.

### Synopsis

```
  list
[--app <value>]
[--env <value>]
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

**Example 1: To list every deployment of an app**

The following `deployment list` example lists the deployments across all
environments, with each one’s ID, environment, status, and creation time. Times
are shown in your local time zone.

```bash
aws amplifygen3 deployment list \
    --app my-app
```

Output:

```
DEPLOYMENT ID  ENVIRONMENT  STATUS     CREATED AT
d-abc123xyz    production   SUCCEEDED  2025-04-01 02:15 PDT
d-def456uvw    preview      SUCCEEDED  2025-03-31 09:02 PDT
d-ghi789rst    preview      FAILED     2025-03-30 04:48 PDT
```

**Example 2: To list the deployments of one environment**

The following `deployment list` example limits the list to one
environment.

```bash
aws amplifygen3 deployment list \
    --app my-app \
    --env preview
```

Output:

```
DEPLOYMENT ID  ENVIRONMENT  STATUS     CREATED AT
d-def456uvw    preview      SUCCEEDED  2025-03-31 09:02 PDT
d-ghi789rst    preview      FAILED     2025-03-30 04:48 PDT
```

To see the details of one deployment, use
`aws amplifygen3 deployment get --id d-abc123xyz`.

Adapted (not in the official docs): `--env production` is added, because `d-abc123xyz` belongs to `production` in the output above and `--env` defaults to `preview`.

```bash
aws amplifygen3 deployment get --id d-abc123xyz --env production
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Only list deployments for this environment (e.g., preview, production). If omitted, deployments for all environments are listed. Shorthand: -e. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The command shown in the official text omits `--env`. The adapted command was not run.

## Related

- [deployment](./deployment.md)
- [deployment-abort](./deployment-abort.md)
- [deployment-authorize](./deployment-authorize.md)
- [deployment-create](./deployment-create.md)
- [deployment-disable](./deployment-disable.md)
- [deployment-get](./deployment-get.md)
- [deployment-promote](./deployment-promote.md)

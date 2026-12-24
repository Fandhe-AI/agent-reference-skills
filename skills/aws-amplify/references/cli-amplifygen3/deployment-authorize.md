---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/authorize.html
---

# authorize

## Signature / Usage

### Description

Authorize a pull request from a forked repository so its preview deployment can build. Amplify does not build fork pull requests on its own, because they contain code from outside your repository: the build is held and no deployment is created until you authorize the commit with this command. The deployment then builds and appears in `aws amplifygen3 deployment list`.

Authorization covers one commit, so each new push to the pull request must be authorized again. Authorizing the same commit twice is safe: a waiting event is sent once. Fork pull-request previews must be turned on for the environment with `aws amplifygen3 env edit --deploy-on-fork-pull-request enable`.

### Synopsis

```
  authorize
commit-hash <value>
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

**To authorize a fork pull-request build**

The following `deployment authorize` example releases the held preview build
for one commit on a pull request from a forked repository.

Amplify does not build fork pull requests on its own, because they contain code
from outside your repository: the build is held and no deployment is created
until you authorize the commit.

Adapted (not in the official docs): the shortened commit hash `a1b2c3d4e5f6` is replaced with a variable, because the argument takes the full 40-character hash. Set `COMMIT_HASH` to the hash of the pull request's latest commit first.

```bash
aws amplifygen3 deployment authorize "${COMMIT_HASH}" \
    --app my-app \
    --env preview
```

Output:

```
Authorized commit a1b2c3d for deployment to environment 'preview'. If its pull-request event was already waiting, the build starts now; otherwise it starts when the event arrives.
  Note: This covers this commit only. A new push to the pull request needs authorizing again.
```

Authorizing a commit that was already authorized sends its event if one is waiting:

```
Commit a1b2c3d was already authorized for environment 'preview'. If its pull-request event was waiting, it was sent now and the build starts.
```

Once the build starts, the deployment appears in
`aws amplifygen3 deployment list`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `commit-hash` | string, required | — | Full 40-character hash of the pull request’s latest commit (not a merge commit). Get it from the authorization link in the pull-request comment, or with `gh pr view PR-NUMBER --json headRefOid --jq .headRefOid`. |
| `--env` | string | — | Environment to deploy the pull request to. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/authorize.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/deployment/authorize.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The example is adapted: the official command passes `a1b2c3d4e5f6`, although `commit-hash` is documented as the full 40-character hash. The `Output:` blocks are the official ones. The adapted command was not run.

## Related

- [deployment](./deployment.md)
- [deployment-abort](./deployment-abort.md)
- [deployment-create](./deployment-create.md)
- [deployment-disable](./deployment-disable.md)
- [deployment-get](./deployment-get.md)
- [deployment-list](./deployment-list.md)
- [deployment-promote](./deployment-promote.md)

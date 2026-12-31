---
source: https://docs.slack.dev/tools/slack-github-action/running-slack-cli-commands
---

# Run Slack CLI commands in a workflow

The `slackapi/slack-github-action/cli` action installs the Slack CLI and runs one command.

## Signature / Usage

Give `command` without the `slack` prefix. Deploy on push:

> **Warning**: every push to `main` redeploys the app, and `--force` continues past warnings. Protect the branch before using this.

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags, and the `GITHUB_TOKEN` is limited to reading the repository.

```yml
name: Deploy an app
on:
  push:
    branches:
      - main
permissions:
  contents: read
jobs:
  deploy:
    name: Deploy to Slack
    runs-on: ubuntu-latest
    steps:
      - name: Checkout the repo
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false

      - name: Deploy the app
        uses: slackapi/slack-github-action/cli@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
        with:
          command: "deploy --app ${{ vars.SLACK_APP_ID }} --force"
          token: ${{ secrets.SLACK_SERVICE_TOKEN }}
```

Validate the manifest after a merge, when only reviewed code runs:

> **Warning**: do not run this on `pull_request`. The CLI runs the project's own hooks to generate the manifest, so a changed hook in a pull request could read the service token.

Adapted (not in the official docs): the job runs on pushes to `main` instead of on pull requests, actions are pinned to commit SHAs instead of version tags, the `GITHUB_TOKEN` is limited to reading the repository, and the checkout does not keep its credentials.

```yaml
on:
  push:
    branches:
      - main
permissions:
  contents: read
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: slackapi/slack-github-action/cli@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
        with:
          command: "manifest validate --app ${{ vars.SLACK_APP_ID }}"
          token: ${{ secrets.SLACK_SERVICE_TOKEN }}
```

## Options / Props

| Input | Default | Purpose |
| --- | --- | --- |
| `command` | — | CLI command and flags |
| `token` | — | [Service token](https://docs.slack.dev/authentication/tokens), appended as `--token` |
| `version` | latest | Pin the CLI version, for example `3.14.0` |

| Output | Type | Meaning |
| --- | --- | --- |
| `ok` | boolean | Exit code was 0 |
| `response` | string | Command output (stdout and stderr together) |
| `time` | number | Unix time the step ended |

## Notes

- Corrected from the official docs: `response` also carries standard error, not only standard output, because [cli/action.yml](https://github.com/slackapi/slack-github-action/blob/main/cli/action.yml) captures the command with `2>&1`.
- Corrected from the official docs: the source validates the manifest on `pull_request` with the service token. That exposes the token to unreviewed code from same-repository branches, so the example runs on `main` only.
- Installation is skipped when `slack` is already on `PATH`.
- Re-running with debug logging adds `--verbose`; you can also add it yourself.
- Get the token with [`slack auth token`](../cli/authorization.md).
- A non-zero exit code fails the step, so later steps are skipped unless their condition lets them run after a failure, such as `if: failure()`.
- The source's collaborator example runs `collaborators add` / `remove`; the [CLI source](https://github.com/slackapi/slack-cli/blob/main/cmd/collaborators/collaborators.go) registers `collaborators` as an alias of `slack collaborator`. The two `slack_collaborators_*` reference pages it links do not exist.

## Related

- [configuration](./configuration.md)
- [CLI CI/CD](../cli/ci-cd.md)
- [collaborator](../cli/collaborator.md)

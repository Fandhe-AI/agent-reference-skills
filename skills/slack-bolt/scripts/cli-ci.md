---
source:
  - https://docs.slack.dev/tools/slack-cli/guides/authorizing-the-slack-cli
  - https://docs.slack.dev/tools/slack-cli/guides/setting-up-ci-cd-with-the-slack-cli
  - https://docs.slack.dev/tools/slack-cli/guides/deploying-the-slack-cli-with-github-actions
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_login
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_revoke
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_deploy
  - https://docs.slack.dev/tools/slack-github-action/running-slack-cli-commands
---

# cli ci

Slack CLI use in CI with a service token. Store the token as a CI secret, for example `SLACK_SERVICE_TOKEN`. To install the CLI in GitHub Actions, see [CLI commands](../references/github-action/cli-commands.md).

## Obtain a service token

> **Warning**: a service token is long-lived, cannot be rotated and does not expire. Never commit or log it.

Run this inside the project (excerpt from https://docs.slack.dev/tools/slack-cli/guides/authorizing-the-slack-cli):

```sh
slack auth token
```

The token is not saved to `credentials.json`. A dedicated service account is recommended, especially in large enterprises.

## Log in with a token read from standard input

Excerpt from the `auth login` examples:

```sh
# Login with a user token read from standard input
slack auth login --token - < token.txt
```

`--token -` reads the token from standard input, also on other commands such as `slack deploy`. Prefer it where process listings or command logs are visible to others, and delete or ignore in version control any file such as `token.txt` that holds a token.

## Disable update checks

Set the `SLACK_SKIP_UPDATE` environment variable to `1`, or pass `--skip-update` (`-s`) on each command.

## Validate the manifest in GitHub Actions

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

## Deploy with a service token

> **Warning**: this deploys the app to the Slack Platform.

Adapted (not in the official docs): the token variable is quoted. Excerpt of the deploy line from the GitHub Actions tutorial, where `SLACK_SERVICE_TOKEN` comes from a repository secret.

```sh
slack deploy -s --token "$SLACK_SERVICE_TOKEN"
```

`--hide-triggers` skips the trigger list and creation prompts. `--manifest-source` with `local` or `remote` resolves manifest differences using that source.

## Deploy without stopping on warnings in GitHub Actions

> **Warning**: this deploys the app, and `--force` ignores warnings and continues.

Adapted (not in the official docs): actions are pinned to commit SHAs instead of version tags, and the checkout does not keep its credentials.

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - uses: slackapi/slack-github-action/cli@0bc3581177d9a0f8d555e07689384b376528e8fa # v4.1.0
    with:
      command: "deploy --app ${{ vars.SLACK_APP_ID }} --force"
      token: ${{ secrets.SLACK_SERVICE_TOKEN }}
```

## Check a Deno app before deploying

Excerpt: the steps of the CI workflow, without the repository and Deno setup steps (https://docs.slack.dev/tools/slack-cli/guides/setting-up-ci-cd-with-the-slack-cli).

```yaml
- name: Verify formatting
  run: deno fmt --check

- name: Run linter
  run: deno lint

- name: Run tests
  run: deno task test

- name: Run type check
  run: deno check *.ts && deno check **/*.ts
```

## Revoke a service token

> **Warning**: this revokes the service token.

Adapted (not in the official docs): the token is read from an environment variable.

```sh
slack auth revoke --token "$SLACK_SERVICE_TOKEN"
```

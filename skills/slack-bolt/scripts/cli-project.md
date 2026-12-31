---
source:
  - https://docs.slack.dev/tools/slack-cli/guides/authorizing-the-slack-cli
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_logout
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_create
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/getting-started
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_init
  - https://docs.slack.dev/tools/bolt-js/creating-an-app
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_run
  - https://docs.slack.dev/tools/slack-cli/guides/developing-locally
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_deploy
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_info
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_diff
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_sync
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_manifest_validate
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_install
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_link
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_unlink
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_settings
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_uninstall
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_delete
  - https://docs.slack.dev/tools/slack-cli/guides/removing-an-app
---

# cli project

Slack CLI commands for login, project creation, local runs, deployment, the manifest and app management. Run project commands from the project directory.

## Log in to a workspace

```sh
slack login
```

Send the printed `/slackauthticket` command in Slack, approve the modal, then paste the challenge code back into the terminal.

## List authorized accounts

Excerpt: the sample output is omitted.

```sh
slack auth list
```

## Log out of all teams

> **Warning**: `--all` logs out of every team, not only one.

Excerpt from the examples:

```sh
slack auth logout --all  # Log out of all team
```

## Create a project

Excerpt from the examples:

```sh
# Create a new project from a template
slack create my-project

# Create a new AI Agent app
slack create agent my-agent-app

# Start a new project from a specific template
slack create my-project -t slack-samples/deno-hello-world
```

Review third-party template code before using it.

## Add CLI support to an existing project

Excerpt from the examples:

```sh
# Initialize a project
slack init
```

## Start the local development server

Excerpt from https://docs.slack.dev/tools/bolt-js/creating-an-app:

```sh
slack run
```

With a start path (excerpt from the `slack run` reference):

```sh
slack platform run ./src/app.py
```

A change to the manifest reinstalls the app while the server is running.

## Uninstall the local app when the server exits

> **Warning**: `--cleanup` uninstalls the local app after exiting.

Excerpt from the examples:

```sh
slack platform run --cleanup
```

## Deploy to the Slack Platform

> **Warning**: this deploys the app to the Slack Platform.

Excerpt from the examples:

```sh
# Select the workspace to deploy to
slack platform deploy
slack platform deploy --team T0123456  # Deploy to a specific team
```

## Validate the manifest

```sh
slack manifest validate
```

## Inspect and compare manifests

Print the manifest from App Config (excerpt from the `manifest info` reference):

```sh
# Print the app manifest gathered from App Config
slack manifest info --source remote
```

Compare it with the project (excerpt from the `manifest diff` reference):

```sh
# Show differences between project manifest and app settings
slack manifest diff
```

## Sync the manifest

> **Warning**: these sync without prompting. `local` pushes the project manifest to app settings, `remote` pulls app settings into the project.

Excerpt from the examples:

```sh
# Push project manifest to app settings without prompting
slack manifest sync --manifest-source=local

# Pull app settings to project manifest without prompting
slack manifest sync --manifest-source=remote
```

## List apps

Excerpt from the examples:

```sh
slack app list  # List all teams with the app installed
```

## Install the app

> **Warning**: `deployed` installs the production app.

Excerpt from the examples:

```sh
# Install a production app to a specific team
slack app install --team T0123456 --environment deployed

# Install a local dev app to a specific team
slack app install --team T0123456 --environment local
```

## Link an existing app

Excerpt from the examples:

```sh
# Add a specific app without using prompts
slack app link --team T0123456789 --app A0123456789 --environment deployed
```

## Unlink an app from the project

> **Warning**: this removes the saved app ID from the project files without deleting the app from Slack.

Excerpt from the examples:

```sh
# Remove a specific app without using prompts
slack app unlink --app A0123456789
```

## Open app settings

Excerpt from the examples:

```sh
# Open app settings for a specific app
slack app settings --app A0123456789
```

Not supported for apps deployed to Run on Slack infrastructure.

## Uninstall an app

> **Warning**: the CLI warns that all triggers, workflows and functions will be deleted. Datastore records are kept.

Excerpt from the examples:

```sh
slack app uninstall  # Uninstall an app from a team
```

## Delete an app

> **Warning**: this permanently deletes the app and all of its data, including datastores. It cannot be undone.

Excerpt from the examples:

```sh
# Delete a specific app from a team
slack app delete --team T0123456 --app local
```

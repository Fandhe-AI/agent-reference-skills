---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_create
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_info
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_update
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_access
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_put
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_update
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_get
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_query
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_count
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_bulk-get
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_bulk-put
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_bulk-delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_init
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_set
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_unset
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_activity
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_add
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_add-secret
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_select-auth
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_remove
---

# cli triggers datastore

Slack CLI commands for triggers, datastores, environment variables, activity logs and external authentication. Datastore and external authentication commands are supported for apps deployed to Slack managed infrastructure.

## Create a trigger

Excerpt from the examples:

```sh
# Create a trigger from a definition file
slack trigger create --trigger-def "triggers/shortcut_trigger.ts"

# Create a trigger for a workflow
slack trigger create --workflow "#/workflows/my_workflow"
```

## List triggers

Excerpt from the examples:

```sh
# List triggers for a specific app
slack trigger list --team T0123456 --app local
```

## Inspect a trigger

Excerpt from the examples:

```sh
# Get details for a specific trigger in a selected workspace
slack trigger info --trigger-id Ft01234ABCD
```

## Update a trigger

> **Warning**: only full replacement is supported, not partial update.

Excerpt from the examples:

```sh
# Update a trigger with a workflow id and title
slack trigger update --trigger-id Ft01234ABCD \
    --workflow "#/workflows/my_workflow" --title "Updated trigger"
```

## Change who can run a trigger

> **Warning**: these commands change who can run the trigger. `--everyone` grants access to everyone.

Excerpt from the examples:

```sh
# Grant everyone access to run a trigger
slack trigger access --trigger-id Ft01234ABCD --everyone

# Grant certain channels access to run a trigger
slack trigger access --trigger-id Ft01234ABCD --grant \
    --channels C012345678

# Revoke certain users access to run a trigger
slack trigger access --trigger-id Ft01234ABCD --revoke \
    --users USLACKBOT,U012345678
```

## Delete a trigger

> **Warning**: this deletes the trigger.

Excerpt from the examples:

```sh
# Delete a specific trigger in a selected workspace
slack trigger delete --trigger-id Ft01234ABCD
```

## Get datastore items

One item (excerpt from the `datastore get` examples):

```sh
# Get an item from the datastore
slack datastore get --datastore tasks '{"id": "42"}'
```

Several items (excerpt from the `datastore bulk-get` examples):

```sh
# Get two items from datastore
slack datastore bulk-get --datastore tasks '{"ids": ["12", "42"]}'
```

## Query and count datastore items

Query (excerpt from the `datastore query` examples):

```sh
# Collect a limited set of items from the datastore
slack datastore query --datastore tasks '{"limit": 8}' --output json
```

Count (excerpt from the `datastore count` examples):

```sh
# Count all items in a datastore
slack datastore count --datastore tasks
```

## Write datastore items

> **Warning**: `put` and `bulk-put` create or replace items, and `update` creates or updates them.

Put (excerpt):

```sh
slack datastore put --datastore tasks '{"item": {"id": "42", "description": "Create a PR", "status": "Done"}}'
```

Update (excerpt):

```sh
slack datastore update --datastore tasks '{"item": {"id": "42", "description": "Create a PR", "status": "Done"}}'
```

Bulk put (excerpt):

```sh
slack datastore bulk-put --datastore tasks '{"items": [{"id": "12", "description": "Create a PR", "status": "Done"}, {"id": "42", "description": "Approve a PR", "status": "Pending"}]}'
```

## Delete datastore items

> **Warning**: these delete items from the datastore.

One item (excerpt):

```sh
slack datastore delete --datastore tasks '{"id": "42"}'
```

Several items (excerpt):

```sh
slack datastore bulk-delete --datastore tasks '{"ids": ["12", "42"]}'
```

## Initialize environment variables from a template

```sh
slack env init  # Initialize environment variables from a template file
```

Copies content from `.env.sample` or `.env.example` into `.env` for variables that do not already exist.

## Set an environment variable

> **Warning**: this changes an environment variable of the project; check whether the name is already in use first.

Excerpt from the examples:

```sh
# Prompt for an environment variable value
slack env set SECRET_PASSWORD
```

## List environment variables

```sh
slack env list  # List all environment variables
```

## Remove an environment variable

> **Warning**: this removes the variable from the project.

Excerpt from the examples:

```sh
slack env unset MAGIC_PASSWORD  # Unset an environment variable
```

## View activity logs

```sh
slack platform activity     # Display app activity logs for an app
slack platform activity -t  # Continuously poll for new activity logs
```

`--level` sets the minimum level displayed (`trace`, `debug`, `info`, `warn`, `error`, `fatal`; default `info`). `--limit` caps the number of logs retrieved (default 100).

## Add an external provider authorization

Excerpt from the examples:

```sh
slack external-auth add -p github
```

## Add a provider client secret

> **Warning**: this adds a client secret for the provider. Do not paste real secrets into scripts or logs.

Adapted (not in the official docs): the secret is read from an environment variable.

```sh
slack external-auth add-secret -p github -x "$OAUTH_CLIENT_SECRET"
```

## Select the authorization a workflow uses

Adapted (not in the official docs): the workflow reference is quoted so the shell does not treat `#` as a comment, and the account is a placeholder.

```sh
slack external-auth select-auth --workflow "#/workflows/workflow_callback" --provider google_provider --external-account user@example.com
```

## Remove external authorizations

> **Warning**: tokens are removed from your app only and are not revoked at the provider. The last command removes all tokens from all providers.

Excerpt from the examples:

```sh
# Remove a token from the specified provider
slack external-auth remove -p github

# Remove all tokens from all providers
slack external-auth remove --all
```

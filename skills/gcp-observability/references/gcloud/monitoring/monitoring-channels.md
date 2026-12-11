---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/monitoring/channels
---

# gcloud monitoring channels

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta monitoring channels create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring channels create - create a new notification channel

SYNOPSIS
    gcloud beta monitoring channels create
        [--channel-content=CHANNEL_CONTENT
          | --channel-content-from-file=PATH_TO_FILE]
        [--channel-labels=[KEY=VALUE,...] --description=DESCRIPTION
          --display-name=DISPLAY_NAME
          --no-enabled --type=TYPE --user-labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following commands setup both email and SMS notification channels for
    the team lead. Note that the display name and description focus on the
    purpose/semantics of the channel rather than its destination. This is a
    best-practice that facilitates swapping/updating notification channels
    in-place (such as when users change teams, projects, roles, companies,
    etc.) with minimal impact to the alerting policies that reference the
    existing channels. It is also a best practice to supply at least two
    channels of different types for a given person.

        $ gcloud beta monitoring channels create \
            --display-name="Foo Team Lead (Primary)" \
            --description="Primary contact method for the Foo team lead" \
            --type=email --user-labels=team=foo,role=lead,ord=1 \
            --channel-labels=email_address=user@example.com \
            --project=PROJECT_ID

        $ gcloud beta monitoring channels create \
            --display-name="Foo Team Lead (Secondary)" \
            --description="Secondary contact method for the Foo team lead" \
            --type=sms --user-labels=team=foo,role=lead,ord=2 \
            --channel-labels=number=123-456-7890 \
            --project=PROJECT_ID
```

### gcloud beta monitoring channels delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources, in the example and in its description, with placeholders (`PROJECT_ID`, `CHANNEL_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring channels delete - delete a notification channel

SYNOPSIS
    gcloud beta monitoring channels delete CHANNEL [--force]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command will delete channel
    projects/PROJECT_ID/notificationChannels/CHANNEL_ID, but only if the channel is not
    actively referenced by existing alerting policies:

        $ gcloud beta monitoring channels delete \
            "projects/PROJECT_ID/notificationChannels/CHANNEL_ID"

    The following command will delete channel
    projects/PROJECT_ID/notificationChannels/CHANNEL_ID, even if the channel is still
    actively referenced by alerting policies; if an existing policy references
    the channel, it will be modified as a side-effect to remove the channel.

        $ gcloud beta monitoring channels delete \
            "projects/PROJECT_ID/notificationChannels/CHANNEL_ID" --force
```

### gcloud beta monitoring channels describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources, in the example and in its description, with placeholders (`PROJECT_ID`, `CHANNEL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring channels describe - describe a notification channel

SYNOPSIS
    gcloud beta monitoring channels describe CHANNEL [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command prints out the JSON format of the configuration for
    the NotificationChannel with the name
    projects/PROJECT_ID/notificationChannels/CHANNEL_ID:

        $ gcloud beta monitoring channels describe \
            "projects/PROJECT_ID/notificationChannels/CHANNEL_ID" --format=json
```

### gcloud beta monitoring channels list

```text
NAME
    gcloud beta monitoring channels list - list notification channels

SYNOPSIS
    gcloud beta monitoring channels list [--type=TYPE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists all notification channels where the user label
    "team" has value "foo" and where the notification channel is of an "email"
    type:

        $ gcloud beta monitoring channels list \
            --filter='type="email" AND userLabels.team="foo"'

    The following command lists all of the email addresses alphabetically:

        $ gcloud beta monitoring channels list --filter='type="email"' \
            --sort-by=labels.email_address \
            --format="value(labels.email_address)"
```

### gcloud beta monitoring channels update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`PROJECT_ID`, `CHANNEL_ID`); the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta monitoring channels update - update a notification channel

SYNOPSIS
    gcloud beta monitoring channels update CHANNEL
        [--channel-content=CHANNEL_CONTENT
          | --channel-content-from-file=PATH_TO_FILE]
        [--fields=[field,...] | --description=DESCRIPTION
          --display-name=DISPLAY_NAME --[no-]enabled --type=TYPE
          --update-channel-labels=[KEY=VALUE,...] --clear-channel-labels
          | --remove-channel-labels=[KEY,...]
          --update-user-labels=[KEY=VALUE,...] --clear-user-labels
          | --remove-user-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates an existing email notification channel to
    point from its original email address to "newaddress@example.com":

        $ gcloud beta monitoring channels update \
            "projects/PROJECT_ID/notificationChannels/CHANNEL_ID" \
            --update-channel-labels=email_address=newaddress@example.com
```

### gcloud alpha monitoring channels config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha monitoring channels config export - export the configuration
        for a Monitoring notification channel

SYNOPSIS
    gcloud alpha monitoring channels config export ([CHANNEL]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a notification channel, run:

        $ gcloud alpha monitoring channels config export \
            my-notification-channel \
            --project=PROJECT_ID

    To export the configuration for a notification channel to a file, run:

        $ gcloud alpha monitoring channels config export \
            my-notification-channel --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a notification channel in Terraform HCL
    format, run:

        $ gcloud alpha monitoring channels config export \
            my-notification-channel --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all notification channels within a
    project, run:

        $ gcloud alpha monitoring channels config export --all \
            --project=PROJECT_ID
```

### gcloud alpha monitoring channels create

```text
NAME
    gcloud alpha monitoring channels create - create a new notification channel

SYNOPSIS
    gcloud alpha monitoring channels create
        [--channel-content=CHANNEL_CONTENT
          | --channel-content-from-file=PATH_TO_FILE]
        [--channel-labels=[KEY=VALUE,...] --description=DESCRIPTION
          --display-name=DISPLAY_NAME
          --no-enabled --type=TYPE --user-labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring channels delete

```text
NAME
    gcloud alpha monitoring channels delete - delete a notification channel

SYNOPSIS
    gcloud alpha monitoring channels delete CHANNEL [--force]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring channels describe

```text
NAME
    gcloud alpha monitoring channels describe - describe a notification channel

SYNOPSIS
    gcloud alpha monitoring channels describe CHANNEL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring channels list

```text
NAME
    gcloud alpha monitoring channels list - list notification channels

SYNOPSIS
    gcloud alpha monitoring channels list [--type=TYPE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha monitoring channels update

```text
NAME
    gcloud alpha monitoring channels update - update a notification channel

SYNOPSIS
    gcloud alpha monitoring channels update CHANNEL
        [--channel-content=CHANNEL_CONTENT
          | --channel-content-from-file=PATH_TO_FILE]
        [--fields=[field,...] | --description=DESCRIPTION
          --display-name=DISPLAY_NAME --[no-]enabled --type=TYPE
          --update-channel-labels=[KEY=VALUE,...] --clear-channel-labels
          | --remove-channel-labels=[KEY,...]
          --update-user-labels=[KEY=VALUE,...] --clear-user-labels
          | --remove-user-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta monitoring channels create` | `--channel-content=CHANNEL_CONTENT` | FLAGS | The channel-content as a string. |
| `gcloud beta monitoring channels create` | `--channel-content-from-file=PATH_TO_FILE` | FLAGS | The path to a JSON or YAML file containing the channel-content. |
| `gcloud beta monitoring channels create` | `--channel-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta monitoring channels create` | `--description=DESCRIPTION` | FLAGS | An optional description for the channel. |
| `gcloud beta monitoring channels create` | `--display-name=DISPLAY_NAME` | FLAGS | The display name for the channel. |
| `gcloud beta monitoring channels create` | `--enabled` | FLAGS | Whether notifications are forwarded to the described channel. |
| `gcloud beta monitoring channels create` | `--type=TYPE` | FLAGS | The type of the notification channel. |
| `gcloud beta monitoring channels create` | `--user-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta monitoring channels delete` | `CHANNEL` | POSITIONAL ARGUMENTS | ID of the notification\_channel or fully qualified identifier for the notification\_channel. |
| `gcloud beta monitoring channels delete` | `--force` | FLAGS | If true, the notification channel will be deleted regardless of its use in alerting policies (the policies will be updated to remove the channel). |
| `gcloud beta monitoring channels describe` | `CHANNEL` | POSITIONAL ARGUMENTS | ID of the notification\_channel or fully qualified identifier for the notification\_channel. |
| `gcloud beta monitoring channels list` | `--type=TYPE` | FLAGS | List only notification channels of this type. |
| `gcloud beta monitoring channels list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta monitoring channels list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta monitoring channels list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta monitoring channels list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta monitoring channels list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta monitoring channels update` | `CHANNEL` | POSITIONAL ARGUMENTS | ID of the Notification Channel or fully qualified identifier for the Notification Channel. |
| `gcloud beta monitoring channels update` | `--channel-content=CHANNEL_CONTENT` | FLAGS | The channel-content as a string. |
| `gcloud beta monitoring channels update` | `--channel-content-from-file=PATH_TO_FILE` | FLAGS | The path to a JSON or YAML file containing the channel-content. |
| `gcloud beta monitoring channels update` | `--fields=[field,...]` | FLAGS | The list of fields to update. |
| `gcloud beta monitoring channels update` | `--description=DESCRIPTION` | FLAGS | An optional description for the channel. |
| `gcloud beta monitoring channels update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name for the channel. |
| `gcloud beta monitoring channels update` | `--[no-]enabled` | FLAGS | Whether notifications are forwarded to the described channel. |
| `gcloud beta monitoring channels update` | `--type=TYPE` | FLAGS | The type of the notification channel. |
| `gcloud beta monitoring channels update` | `--update-channel-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta monitoring channels update` | `--clear-channel-labels` | FLAGS | Remove all labels. |
| `gcloud beta monitoring channels update` | `--remove-channel-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud beta monitoring channels update` | `--update-user-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta monitoring channels update` | `--clear-user-labels` | FLAGS | Remove all labels. |
| `gcloud beta monitoring channels update` | `--remove-user-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud alpha monitoring channels config export` | `CHANNEL` | POSITIONAL ARGUMENTS | ID of the notification\_channel or fully qualified identifier for the notification\_channel. |
| `gcloud alpha monitoring channels config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha monitoring channels config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha monitoring channels config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`CHANNEL_ID`), also in their descriptions.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `user@somedomain.tld`, `newaddress@newdomain.tld` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `user@example.com` for `user@somedomain.tld`, `newaddress@example.com` for `newaddress@newdomain.tld`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/monitoring/channels (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

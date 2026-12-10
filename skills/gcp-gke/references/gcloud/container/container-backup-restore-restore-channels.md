---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/restore-channels
---

# gcloud container backup-restore restore-channels

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container backup-restore restore-channels create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the destination project with the `DESTINATION_PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-channels create - create a
        restore channel

SYNOPSIS
    gcloud beta container backup-restore restore-channels create
        (RESTORE_CHANNEL : --location=LOCATION)
        --destination-project=DESTINATION_PROJECT [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a restore channel my-restore-channel in project PROJECT_ID in
    location us-central1 with destination project projects/DESTINATION_PROJECT_ID,
    run:

        $ gcloud beta container backup-restore restore-channels create \
            my-restore-channel --project=PROJECT_ID --location=us-central1 \
            --destination-project=projects/DESTINATION_PROJECT_ID
```

### gcloud beta container backup-restore restore-channels delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_CHANNEL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-channels delete - delete a
        restore channel

SYNOPSIS
    gcloud beta container backup-restore restore-channels delete
        (RESTORE_CHANNEL : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a restore channel RESTORE_CHANNEL_ID in project PROJECT_ID in
    location us-central1, run:

        $ gcloud beta container backup-restore restore-channels delete \
            RESTORE_CHANNEL_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore restore-channels describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_CHANNEL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-channels describe - describe a
        restore channel

SYNOPSIS
    gcloud beta container backup-restore restore-channels describe
        (RESTORE_CHANNEL : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a restore channel RESTORE_CHANNEL_ID in project PROJECT_ID in
    location us-central1, run:

        $ gcloud beta container backup-restore restore-channels describe \
            RESTORE_CHANNEL_ID --project=PROJECT_ID --location=us-central1
```

### gcloud beta container backup-restore restore-channels list

```text
NAME
    gcloud beta container backup-restore restore-channels list - list restore
        channels

SYNOPSIS
    gcloud beta container backup-restore restore-channels list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all restore channels in project my-project in location us-central1,
    run:

        $ gcloud beta container backup-restore restore-channels list \
            --project=my-project --location=us-central1

    To list all restore channels in project my-project across all locations,
    run:

        $ gcloud beta container backup-restore restore-channels list \
            --project=my-project
```

### gcloud beta container backup-restore restore-channels update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_CHANNEL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container backup-restore restore-channels update - update a
        restore channel

SYNOPSIS
    gcloud beta container backup-restore restore-channels update
        (RESTORE_CHANNEL : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a restore channel RESTORE_CHANNEL_ID in project PROJECT_ID in
    location us-central1 to add new description, run:

        $ gcloud beta container backup-restore restore-channels update \
            RESTORE_CHANNEL_ID --project=PROJECT_ID --location=us-central1 \
            --description="New description"
```

### gcloud alpha container backup-restore restore-channels create

```text
NAME
    gcloud alpha container backup-restore restore-channels create - create a
        restore channel

SYNOPSIS
    gcloud alpha container backup-restore restore-channels create
        (RESTORE_CHANNEL : --location=LOCATION)
        --destination-project=DESTINATION_PROJECT [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-channels delete

```text
NAME
    gcloud alpha container backup-restore restore-channels delete - delete a
        restore channel

SYNOPSIS
    gcloud alpha container backup-restore restore-channels delete
        (RESTORE_CHANNEL : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-channels describe

```text
NAME
    gcloud alpha container backup-restore restore-channels describe - describe
        a restore channel

SYNOPSIS
    gcloud alpha container backup-restore restore-channels describe
        (RESTORE_CHANNEL : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-channels list

```text
NAME
    gcloud alpha container backup-restore restore-channels list - list restore
        channels

SYNOPSIS
    gcloud alpha container backup-restore restore-channels list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container backup-restore restore-channels update

```text
NAME
    gcloud alpha container backup-restore restore-channels update - update a
        restore channel

SYNOPSIS
    gcloud alpha container backup-restore restore-channels update
        (RESTORE_CHANNEL : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container backup-restore restore-channels create` | `RESTORE_CHANNEL` | POSITIONAL ARGUMENTS | ID of the restore channel or fully qualified identifier for the restore channel. |
| `gcloud beta container backup-restore restore-channels create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-channels create` | `--destination-project=DESTINATION_PROJECT` | REQUIRED FLAGS | The project where Restores are allowed to be created. |
| `gcloud beta container backup-restore restore-channels create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restore-channels create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the restore channel. |
| `gcloud beta container backup-restore restore-channels create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta container backup-restore restore-channels delete` | `RESTORE_CHANNEL` | POSITIONAL ARGUMENTS | ID of the restore channel or fully qualified identifier for the restore channel. |
| `gcloud beta container backup-restore restore-channels delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-channels delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restore-channels delete` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore restore-channels describe` | `RESTORE_CHANNEL` | POSITIONAL ARGUMENTS | ID of the restore channel or fully qualified identifier for the restore channel. |
| `gcloud beta container backup-restore restore-channels describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-channels list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta container backup-restore restore-channels list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta container backup-restore restore-channels list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta container backup-restore restore-channels list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta container backup-restore restore-channels list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta container backup-restore restore-channels list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta container backup-restore restore-channels update` | `RESTORE_CHANNEL` | POSITIONAL ARGUMENTS | ID of the restore channel or fully qualified identifier for the restore channel. |
| `gcloud beta container backup-restore restore-channels update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location. |
| `gcloud beta container backup-restore restore-channels update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta container backup-restore restore-channels update` | `--description=DESCRIPTION` | FLAGS | The description of the restore channel. |
| `gcloud beta container backup-restore restore-channels update` | `--etag=ETAG` | FLAGS | The etag is used for optimistic concurrency control as a way to help prevent simultaneous updates or deletes of a resource from overwriting each other. |
| `gcloud beta container backup-restore restore-channels update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta container backup-restore restore-channels update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta container backup-restore restore-channels update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RESTORE_CHANNEL_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/backup-restore/restore-channels (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

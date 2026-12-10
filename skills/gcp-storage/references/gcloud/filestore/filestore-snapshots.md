---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/filestore/snapshots
---

# gcloud filestore snapshots

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha filestore snapshots create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha filestore snapshots create - create a Filestore snapshot

SYNOPSIS
    gcloud alpha filestore snapshots create SNAPSHOT --file-share=FILE_SHARE
        --instance=INSTANCE --instance-zone=INSTANCE_ZONE [--async]
        [--labels=[KEY=VALUE,...]] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a snapshot with the name 'my-snapshot' from an instance called
    'my-instance' in 'us-central1-c' and the source file share called 'my-fs',
    run:

        $ gcloud alpha filestore snapshots create my-snapshot \
            --instance=my-instance --file-share=my-fs \
            --instance-zone=us-central1-c \
            --project=PROJECT_ID

    To create a snapshot with the name 'my-snapshot' in a particular region
    like 'us-central1' from an instance called 'my-instance' in 'us-central1-c'
    and the source file share called 'my-fs', run:

        $ gcloud alpha filestore snapshots create my-snapshot \
            --instance=my-instance --file-share=my-fs \
            --instance-zone=us-central1-c --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha filestore snapshots delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SNAPSHOT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha filestore snapshots delete - delete a Filestore snapshot

SYNOPSIS
    gcloud alpha filestore snapshots delete SNAPSHOT
        (--region=REGION | --zone=ZONE) [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes a snapshot with the name 'SNAPSHOT_ID' in the
    region us-central1:

        $ gcloud alpha filestore snapshots delete SNAPSHOT_ID \
            --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha filestore snapshots describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SNAPSHOT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha filestore snapshots describe - describe a Filestore snapshot

SYNOPSIS
    gcloud alpha filestore snapshots describe SNAPSHOT
        (--region=REGION | --zone=ZONE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display all data associated with a snapshot of the name 'SNAPSHOT_ID' in
    the region us-central1:

        $ gcloud alpha filestore snapshots describe SNAPSHOT_ID \
            --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha filestore snapshots list

```text
NAME
    gcloud alpha filestore snapshots list - list Filestore snapshots

SYNOPSIS
    gcloud alpha filestore snapshots list [--region=REGION | --zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list up to five snapshots, run:

        $ gcloud alpha filestore snapshots list --limit=5
```

### gcloud alpha filestore snapshots update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SNAPSHOT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha filestore snapshots update - update a Filestore snapshot

SYNOPSIS
    gcloud alpha filestore snapshots update SNAPSHOT
        (--region=REGION | --zone=ZONE) [--async] [--description=DESCRIPTION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates the Filestore Snapshot named 'SNAPSHOT_ID' in
    region us-central1 to change the description to 'A new description.'

        $ gcloud alpha filestore snapshots update SNAPSHOT_ID \
             --region=us-central1 --description="A new description." \
             --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha filestore snapshots create` | `SNAPSHOT` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore snapshot you want to create. |
| `gcloud alpha filestore snapshots create` | `--file-share=FILE_SHARE` | REQUIRED FLAGS | File share name on the Filestore instance to snapshot. |
| `gcloud alpha filestore snapshots create` | `--instance=INSTANCE` | REQUIRED FLAGS | Share name of the Filestore instance you want to snapshot. |
| `gcloud alpha filestore snapshots create` | `--instance-zone=INSTANCE_ZONE` | REQUIRED FLAGS | Zone of the Filestore instance. |
| `gcloud alpha filestore snapshots create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha filestore snapshots create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud alpha filestore snapshots create` | `--region=REGION` | OPTIONAL FLAGS | Region (e.g. us-central1) for the regional snapshot. |
| `gcloud alpha filestore snapshots delete` | `SNAPSHOT` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore snapshot you want to delete. |
| `gcloud alpha filestore snapshots delete` | `--region=REGION` | REQUIRED FLAGS | Compute region (e.g. us-central1) for the snapshot. |
| `gcloud alpha filestore snapshots delete` | `--zone=ZONE` | REQUIRED FLAGS | Compute zone (e.g. us-central1-c) for the snapshot. |
| `gcloud alpha filestore snapshots delete` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha filestore snapshots describe` | `SNAPSHOT` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore snapshot you want to create. |
| `gcloud alpha filestore snapshots describe` | `--region=REGION` | REQUIRED FLAGS | Region (e.g. us-central1) for the snapshot. |
| `gcloud alpha filestore snapshots describe` | `--zone=ZONE` | REQUIRED FLAGS | Zone (e.g. us-central1-c) for the snapshot. |
| `gcloud alpha filestore snapshots list` | `--region=REGION` | FLAGS | The region of the Snapshots to display. |
| `gcloud alpha filestore snapshots list` | `--zone=ZONE` | FLAGS | The zone of the Local Snapshots to display. |
| `gcloud alpha filestore snapshots list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha filestore snapshots list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha filestore snapshots list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha filestore snapshots list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha filestore snapshots list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha filestore snapshots update` | `SNAPSHOT` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore snapshot you want to update. |
| `gcloud alpha filestore snapshots update` | `--region=REGION` | REQUIRED FLAGS | Compute region (e.g. us-central1) for the snapshot. |
| `gcloud alpha filestore snapshots update` | `--zone=ZONE` | REQUIRED FLAGS | Compute zone (e.g. us-central1-c) for the snapshot. |
| `gcloud alpha filestore snapshots update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha filestore snapshots update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the snapshot. |
| `gcloud alpha filestore snapshots update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud alpha filestore snapshots update` | `--clear-labels` | OPTIONAL FLAGS | Remove all labels. |
| `gcloud alpha filestore snapshots update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SNAPSHOT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/filestore/snapshots (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
